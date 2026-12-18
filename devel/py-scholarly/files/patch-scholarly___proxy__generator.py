Description: httpx 0.28 removed the proxies= argument of httpx.Client, so
  every ProxyGenerator mode (SingleProxy, FreeProxies, ScraperAPI,
  Luminati, Tor) raised TypeError.  Build one proxied HTTPTransport per
  scheme and pass them as mounts=, which works with httpx releases before
  and after 0.28.  Upstream PR #564 (merged to develop, unreleased)
  passes proxy= taken from the https:// entry only, which drops a
  separate http proxy and needs httpx >= 0.26 (no proxy= before that).
  _check_proxy() handed requests the httpx-style keys 'http://' and
  'https://', which requests ignores, so the check went direct and any
  proxy, even a dead one, was reported as working.  Use bare scheme keys
  (upstream develop makes the same change).
  _use_proxy() prefixed a scheme even when one was given, turning
  https="http://h:p" into "https://http://h:p" and the Tor socks5:// URL
  into "http://socks5://...".  Only add "http://" when there is no "://".
  The Selenium captcha fallback read self._proxies['http'] (KeyError, the
  keys are 'http://') and used Selenium 3 APIs (DesiredCapabilities,
  positional chromedriver path).  Port it to Selenium 4: pass the proxy
  as --proxy-server (Chrome) or a Proxy on FirefoxOptions (http and
  socks5), and the chromedriver path through a Service.
  The drivers are taken from PATH via shutil.which() (chromedriver,
  geckodriver) and passed as a Service; Selenium Manager has no FreeBSD
  binary and a bare Service("chromedriver") is resolved against the cwd.
  Without a driver on PATH, Selenium's own lookup and error are kept.
Issue ID: https://github.com/scholarly-python-package/scholarly/issues/561
  https://github.com/scholarly-python-package/scholarly/issues/572
  https://github.com/scholarly-python-package/scholarly/issues/577
  (proxy check, scheme prefix and Selenium 4:
  https://github.com/scholarly-python-package/scholarly/pull/591)
Changeset: none (upstream alternative for the httpx part: PR #564, commit
  1b065eed19eb; develop still has the Selenium 3 code)
TODO: Drop the httpx part once a scholarly release ships an httpx 0.28
  compatible _new_session, and the rest once a release includes #591.

--- scholarly/_proxy_generator.py.orig	2023-01-16 22:00:47 UTC
+++ scholarly/_proxy_generator.py
@@ -1,6 +1,7 @@
 from typing import Callable
 from fp.fp import FreeProxy
 import random
+import shutil
 import logging
 import time
 import requests
@@ -13,6 +14,9 @@ from selenium.webdriver.support.wait imp
 from selenium.webdriver.common.by import By
 from selenium.common.exceptions import WebDriverException, UnexpectedAlertPresentException
 from selenium.webdriver.firefox.options import Options as FirefoxOptions
+from selenium.webdriver.chrome.service import Service as ChromeService
+from selenium.webdriver.firefox.service import Service as FirefoxService
+from selenium.webdriver.common.proxy import Proxy, ProxyType
 from urllib.parse import urlparse
 from contextlib import contextmanager
 from deprecated import deprecated
@@ -136,7 +140,10 @@ class ProxyGenerator(object):
         :rtype: {bool}
         """
         with requests.Session() as session:
-            session.proxies = proxies
+            # requests keys proxies by bare scheme ('http'), not by the
+            # httpx-style 'http://' prefix used elsewhere in this class.
+            session.proxies = {scheme.split(':')[0]: url
+                               for scheme, url in proxies.items() if url}
             try:
                 resp = session.get("http://httpbin.org/ip", timeout=self._TIMEOUT)
                 if resp.status_code == 200:
@@ -189,12 +196,14 @@ class ProxyGenerator(object):
         :returns: whether or not the proxy was set up successfully
         :rtype: {bool}
         """
-        if http[:4] != "http":
+        # Only add a scheme when none is given, so that http:// proxies
+        # for https and socks5:// (Tor) proxies are kept intact.
+        if "://" not in http:
             http = "http://" + http
         if https is None:
             https = http
-        elif https[:5] != "https":
-            https = "https://" + https
+        elif "://" not in https:
+            https = "http://" + https
 
         proxies = {'http://': http, 'https://': https}
         if self.proxy_mode == ProxyMode.SCRAPERAPI:
@@ -363,32 +372,37 @@ class ProxyGenerator(object):
                 self.logger.info("Neither Chrome nor Firefox/Geckodriver found in PATH")
 
     def _get_chrome_webdriver(self):
-        if self._proxy_works:
-            webdriver.DesiredCapabilities.CHROME['proxy'] = {
-                "httpProxy": self._proxies['http'],
-                "sslProxy": self._proxies['https'],
-                "proxyType": "MANUAL"
-            }
-
         options = webdriver.ChromeOptions()
         options.add_argument('--headless')
-        self._webdriver = webdriver.Chrome('chromedriver', options=options)
+        if self._proxy_works:
+            options.add_argument("--proxy-server=http={};https={}".format(
+                self._proxies['http://'], self._proxies['https://']))
+        # Selenium Manager has no FreeBSD binary: use the driver on PATH.
+        driver = shutil.which('chromedriver')
+        kwargs = {"service": ChromeService(executable_path=driver)} if driver else {}
+        self._webdriver = webdriver.Chrome(options=options, **kwargs)
         self._webdriver.get("https://scholar.google.com")  # Need to pre-load to set cookies later
 
         return self._webdriver
 
     def _get_firefox_webdriver(self):
-        if self._proxy_works:
-            # Redirect webdriver through proxy
-            webdriver.DesiredCapabilities.FIREFOX['proxy'] = {
-                "httpProxy": self._proxies['http'],
-                "sslProxy": self._proxies['https'],
-                "proxyType": "MANUAL",
-            }
-
         options = FirefoxOptions()
         options.add_argument('--headless')
-        self._webdriver = webdriver.Firefox(options=options)
+        if self._proxy_works:
+            # Redirect webdriver through proxy
+            cfg = {"proxyType": ProxyType.MANUAL}
+            for key, url in (("httpProxy", self._proxies['http://']),
+                             ("sslProxy", self._proxies['https://'])):
+                u = urlparse(url)
+                if u.scheme.startswith("socks"):
+                    cfg.update(socksProxy=f"{u.hostname}:{u.port}",
+                               socksVersion=int(u.scheme[5:6] or 5))
+                else:
+                    cfg[key] = f"{u.hostname}:{u.port}"
+            options.proxy = Proxy(cfg)
+        driver = shutil.which('geckodriver')
+        kwargs = {"service": FirefoxService(executable_path=driver)} if driver else {}
+        self._webdriver = webdriver.Firefox(options=options, **kwargs)
         self._webdriver.get("https://scholar.google.com")  # Need to pre-load to set cookies later
 
         # It might make sense to (pre)set cookies as well, e.g., to set a GSP ID.
@@ -475,19 +489,36 @@ class ProxyGenerator(object):
         # self._session.headers.update(_HEADERS)
         init_kwargs.update(headers=_HEADERS)
 
+        # httpx 0.28 removed Client(proxies=...); route each scheme
+        # through its own proxied transport instead.
+        requested = init_kwargs.pop("proxies", None)
         if self._proxy_works:
-            init_kwargs["proxies"] = proxies #.get("http", None)
             self._proxies = proxies
             if self.proxy_mode is ProxyMode.SCRAPERAPI:
                 # SSL Certificate verification must be disabled for
                 # ScraperAPI requests to work.
                 # https://www.scraperapi.com/documentation/
                 init_kwargs["verify"] = False
+            requested = proxies
+        if requested:
+            mounts = self._proxy_mounts(requested,
+                                        init_kwargs.get("verify", True))
+            if mounts:
+                init_kwargs["mounts"] = mounts
         self._session = httpx.Client(**init_kwargs)
         self._webdriver = None
 
         return self._session
 
+    @staticmethod
+    def _proxy_mounts(proxies, verify=True):
+        """Translate a {'http://': url, 'https://': url} mapping into
+        httpx transport mounts (works with httpx before and after 0.28).
+        """
+        return {scheme: httpx.HTTPTransport(proxy=httpx.Proxy(url),
+                                            verify=verify)
+                for scheme, url in proxies.items() if url}
+
     def _close_session(self):
         if self._session:
             self._session.close()
