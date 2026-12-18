Description: ProxyGenerator stores proxies under the httpx-style keys
  'http://' and 'https://', so _proxies.get('http') was always None and
  the proxy generator never learned which proxy had failed.
Issue ID: https://github.com/scholarly-python-package/scholarly/pull/591
Changeset: none
TODO: Drop once a release includes it.

--- scholarly/_navigator.py.orig	2023-01-16 22:00:47 UTC
+++ scholarly/_navigator.py
@@ -177,7 +177,7 @@ class Navigator(object, metaclass=Single
 
             tries += 1
             try:
-                session, timeout = pm.get_next_proxy(num_tries = tries, old_timeout = timeout, old_proxy=pm._proxies.get('http', None))
+                session, timeout = pm.get_next_proxy(num_tries = tries, old_timeout = timeout, old_proxy=pm._proxies.get('http://', None))
             except Exception:
                 self.logger.info("No other secondary connections possible. "
                                  "Using the primary proxy for all requests.")
