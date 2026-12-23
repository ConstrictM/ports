PORTNAME=	onlyoffice-documentserver
DISTVERSIONPREFIX=	v
DISTVERSION=	10.0.0
PORTREVISION=	4
CATEGORIES=	www
MASTER_SITES+=	LOCAL/mikael/v8/:source1 \
		https://nodejs.org/dist/v${_PKGFETCH_NODE_VERSION}/:source2 \
		https://github.com/fsbruva/onlyoffice-DS-build-support/releases/download/${_CACHE_TAG}/:source3 \
		https://github.com/hunspell/hyphen/releases/download/v${_HYPHEN_VERSION}/:hyphen
DISTFILES+=	v8-8.9.255.25_all.tar.gz:source1 \
		node-v${_PKGFETCH_NODE_VERSION}.tar.gz:source2 \
		onlyoffice-DS-npm-cache-${_CACHE_TAG}.tar.gz:source3 \
		onlyoffice-DS-sdkjs-plugins-${_CACHE_TAG}.tar.gz:source3 \
		hyphen-${_HYPHEN_VERSION}.tar.gz:hyphen

EXTRACT_ONLY=	${DISTNAME}${EXTRACT_SUFX} ${_DISTFILES:M*_GH0.tar.gz}

MAINTAINER=	fsbruva@yahoo.com
COMMENT=	Secure office and productivity apps
WWW=		https://www.onlyoffice.com/

LICENSE=	AGPLv3
LICENSE_FILE=	${WRKSRC}/LICENSE

ONLY_FOR_ARCHS=	aarch64 amd64
ONLY_FOR_ARCHS_REASON=	Upstream only supports amd64 and arm64

# node version used with "npm install" inside ${WRKSRC}/yao-pkg
# kept in sync with patch-build__tools_scripts_build__server.py and patch-document-server-package_Makefile
_DS_BUILD=		169
_PKGFETCH_NODE_VERSION=	26.15.1
_CACHE_TAG=		${_DS_TAGNAME}-202612220324
_HYPHEN_VERSION=	2.8.10
# end of cache build config

_NODE_DISTFILE=		node-v${_PKGFETCH_NODE_VERSION}.tar.gz
_NODE_WRKSRC=		${WRKDIR}/.node-build/node
_NODE_INSTALL_PREFIX=   ${WRKDIR}/.node-install
_NODE_BINARY=		${_NODE_WRKSRC}/out/Release/node

BUILD_DEPENDS=	${PYTHON_PKGNAMEPREFIX}Jinja2>=0:devel/py-Jinja2@${PY_FLAVOR} \
		asio>0:net/asio \
		boost-libs>0:devel/boost-libs \
		glib>=2.54:devel/glib20 \
		gn:devel/gn \
		ninja:devel/ninja \
		npm:www/npm-node26 \
		optipng:graphics/optipng

# These are the direct ONLYOFFICE dependencies
LIB_DEPENDS=	libboost_regex.so:devel/boost-libs \
		libbrotlicommon.so:archivers/brotli \
		libbrotlidec.so:archivers/brotli \
		libcurl.so:ftp/curl \
		libetonyek-0.1.so:graphics/libetonyek01 \
		libgumbo.so:devel/gumbo \
		libharfbuzz.so:print/harfbuzz \
		libheif.so:graphics/libheif \
		libicudata.so:devel/icu \
		libicuuc.so:devel/icu \
		libmd4c-html.so:textproc/md4c \
		libmd4c.so:textproc/md4c \
		libodfgen-0.1.so:textproc/libodfgen01 \
		librevenge-0.0.so:textproc/librevenge \
		libvips.so:graphics/vips

# These are the shared libs needed for building Node.JS
LIB_DEPENDS+=	libada.so:devel/libada \
		libcares.so:dns/c-ares \
		libffi.so:devel/libffi \
		libicui18n.so:devel/icu \
		libllhttp.so:www/llhttp \
		libnghttp2.so:www/libnghttp2 \
		libuv.so:devel/libuv \
		libzstd.so:archivers/zstd

RUN_DEPENDS=	${LOCALBASE}/share/certs/ca-root-nss.crt:security/ca_root_nss \
		${PYTHON_PKGNAMEPREFIX}supervisor>0:sysutils/py-supervisor@${PY_FLAVOR} \
		nginx:www/nginx \
		webfonts>=0:x11-fonts/webfonts

USES=		autoreconf:build compiler:c++20-lang cpe dos2unix fakeroot gettext-runtime \
		gmake gnome iconv:wchar_t java:build localbase pkgconfig python:build qt:6 \
		sqlite ssl trigger

BROKEN_SSL=	boringssl libressl libressl-devel
BROKEN_SSL_REASON=	upstream Node.js requires OpenSSL

CPE_VENDOR=	onlyoffice
CPE_PRODUCT=	document_server

DOS2UNIX_FILES=	document-server-package/common/documentserver/nginx/includes/http-common.conf.m4

USE_GITHUB=	yes
GH_ACCOUNT=	ONLYOFFICE
GH_PROJECT=	DocumentServer
_DS_TAGNAME=	${DISTVERSIONPREFIX}${DISTVERSION}.${_DS_BUILD}
GH_TUPLE=	ONLYOFFICE:build_tools:${_DS_TAGNAME}:buildtools/build_tools \
		ONLYOFFICE:core:${_DS_TAGNAME}:core/core \
		ONLYOFFICE:core-fonts:${_DS_TAGNAME}:corefonts/core-fonts \
		ONLYOFFICE:dictionaries:${_DS_TAGNAME}:dictionaries/dictionaries \
		ONLYOFFICE:document-formats:${_DS_TAGNAME}:df/document-formats \
		ONLYOFFICE:document-server-integration:${_DS_TAGNAME}:dsi/document-server-integration \
		ONLYOFFICE:document-server-package:${_DS_TAGNAME}:dsp/document-server-package \
		ONLYOFFICE:document-templates:${_DS_TAGNAME}:dt/document-templates \
		ONLYOFFICE:sdkjs:${_DS_TAGNAME}:sdkjs/sdkjs \
		ONLYOFFICE:server:${_DS_TAGNAME}:server/server \
		ONLYOFFICE:web-apps:${_DS_TAGNAME}:webapps/web-apps \
		ONLYOFFICE:DocumentBuilder:${DISTVERSIONPREFIX}${DISTVERSION}:document_builder/DocumentBuilder \
		jasenhuang:katana-parser:be6df45:jasenhuang_katana/core/Common/3dParty/html/katana-parser \
		GNOME:libxml2:v2.15.4:gnome_xml2/core/Common/3dParty/libxml/libxml2

USE_GNOME+=glib20

JAVA_VERSION=	11+

USE_LDCONFIG=	yes
USE_QT=		base:build

MAKE_ENV=	BUILD_NUMBER=${_DS_BUILD} \
		NODE_OPTIONS=--max-old-space-size=3072 \
		npm_package_config_node_gyp_nodedir=${_NODE_INSTALL_PREFIX}${PREFIX} \
		npm_package_config_node_gyp_python=${PYTHON_CMD} \
		PKG_NODE_PATH=${_NODE_BINARY} \
		PRODUCT_VERSION=${DISTVERSION} \
		PYTHON=${PYTHON_CMD}

# Don't create __pycache__ directory when executing node-gyp
# This is a workaround to avoid filesystem violations during poudriere build
MAKE_ENV+=	PYTHONDONTWRITEBYTECODE=1

# pkg-generated executables contain an appended Node.js runtime and application
# payload, which must not be stripped. INSTALL_SCRIPT preserves these files,
# but stage-qa still reports them as unstripped; suppress that check.
QA_ENV+=	IGNORE_QA_stripped=1

ETCDIR=		${PREFIX}/etc/onlyoffice
WWWDIR=		${PREFIX}/www/onlyoffice

BINARY_ALIAS=	python=${PYTHON_CMD}

SUB_FILES=	npm onlyoffice.newsyslog.sample pkg-message \
		ds-docservice.conf ds-metrics.conf
SUB_LIST=	DS_GROUPNAME=${DS_GROUPNAME} \
		DS_USERNAME=${DS_USERNAME} \
		DS_LOGDIR=${DS_LOGDIR} \
		DS_DBDIR=${DS_DBDIR}

DS_USERNAME=	onlyoffice
DS_GROUPNAME=	onlyoffice
DS_LOGROOT=	/var/log/onlyoffice
DS_DBROOT=	/var/db/onlyoffice
DS_LOGDIR=	${DS_LOGROOT}/documentserver
DS_DBDIR=	${DS_DBROOT}/documentserver

USERS=		${DS_USERNAME}
GROUPS=		${DS_GROUPNAME}

PLIST_SUB=	DS_GROUPNAME=${DS_GROUPNAME} \
		DS_USERNAME=${DS_USERNAME} \
		DS_LOGROOT=${DS_LOGROOT} \
		DS_DBROOT=${DS_DBROOT} \
		DS_LOGDIR=${DS_LOGDIR} \
		DS_DBDIR=${DS_DBDIR} \
		SHARP_NODE_FILE=${_SHARP_NODE_FILE}

OPTIONS_DEFINE_amd64=		LLVM_PORTS
LLVM_PORTS_DESC=		Use LLVM/clang from ports instead of base system

.include <bsd.port.pre.mk>

.if ${ARCH} == aarch64
EXTRA_PATCHES+=			${PATCHDIR}/extra-patch-aarch64-clang20
# Map FreeBSD ARCH to the node/sharp platform-arch suffix
_SHARP_NODE_ARCH=		arm64v8
.else
_SHARP_NODE_ARCH=		x64
.endif

.if ${ARCH} == aarch64 || ${PORT_OPTIONS:MLLVM_PORTS}
BUILD_DEPENDS+=	clang${LLVM_DEFAULT}:devel/llvm${LLVM_DEFAULT}
BINARY_ALIAS+=	ar=${LOCALBASE}/bin/llvm-ar${LLVM_DEFAULT} \
		c++=${LOCALBASE}/bin/clang++${LLVM_DEFAULT} \
		cc=${LOCALBASE}/bin/clang${LLVM_DEFAULT} \
		cpp=${LOCALBASE}/bin/clang-cpp${LLVM_DEFAULT} \
		ld=${LOCALBASE}/bin/ld.lld${LLVM_DEFAULT} \
		nm=${LOCALBASE}/bin/llvm-nm${LLVM_DEFAULT}
.endif

# Node binding needs .so suffix for proxydeps QA checks
_SHARP_NODE_FILE=	sharp-freebsd-${_SHARP_NODE_ARCH}.node.so
_SHARP_INSTALL_DIR=	${WWWDIR}/documentserver/server/DocService/sharp
# Root of the assembled ONLYOFFICE installation tree
_DS_HOME=	${WRKSRC}/document-server-package/common/documentserver/home

post-extract:
# Direct extraction for V8
	@${TAR} -xf ${DISTDIR}/v8-8.9.255.25_all.tar.gz \
		-C ${WRKSRC}/core/Common/3dParty/v8_89

# Direct extraction for hyphen
	@${MKDIR} ${WRKSRC}/core/Common/3dParty/hyphen/hyphen
	@${TAR} -xf ${DISTDIR}/hyphen-${_HYPHEN_VERSION}.tar.gz \
		-C ${WRKSRC}/core/Common/3dParty/hyphen/hyphen \
		--strip-components 1

# Direct extraction for NPM Cache
	@${TAR} -xf ${DISTDIR}/onlyoffice-DS-npm-cache-${_CACHE_TAG}.tar.gz \
		-C ${WRKDIR}

# Direct extraction for sdkjs-plugins cache
	@${TAR} -xf ${DISTDIR}/onlyoffice-DS-sdkjs-plugins-${_CACHE_TAG}.tar.gz \
		-C ${WRKSRC}

# Direct extraction for Node.JS tarball
	@${MKDIR} ${_NODE_WRKSRC}
	@${TAR} -xf ${DISTDIR}/${_NODE_DISTFILE} \
		-C ${_NODE_WRKSRC} --strip-components=1


	@${MV} ${WRKSRC}/server/Common/config/production-linux.json ${WRKSRC}/server/Common/config/production-freebsd.json
	@${MV} ${WRKSRC}/server/Common/config/development-linux.json ${WRKSRC}/server/Common/config/development-freebsd.json

# linux has moved to systemd init files, continue to using supervisord for now
	${MKDIR} ${WRKSRC}/document-server-package/common/documentserver/supervisor
	${CP} ${FILESDIR}/ds.conf \
		${WRKSRC}/document-server-package/common/documentserver/supervisor

# Files whose only placeholder is %%LOCALBASE%% (paths relative to ${WRKSRC})
_LOCALBASE_FILES=	core/Apple/IWork.pro \
			core/Common/3dParty/boost/boost.pri \
			core/Common/3dParty/brotli/brotli.pri \
			core/Common/3dParty/heif/heif.pri \
			core/Common/3dParty/html/gumbo.pri \
			core/Common/3dParty/icu/icu.pri \
			core/Common/3dParty/md/md2html.pri \
			core/Common/3dParty/v8_89/v8/buildtools/third_party/libc++/BUILD.gn \
			core/DesktopEditor/fontengine/ApplicationFonts.cpp \
			core/X2tConverter/build/Qt/X2tConverter.pri \
			web-apps/build/patches/optipng-bin+5.1.0.patch

_PKGFETCH_NODE_MAJOR=	${_PKGFETCH_NODE_VERSION:C/^([0-9]+)\..*/\1/}

post-patch:
# Apply the combined FreeBSD www/nodeXX and yao-pkg/pkg-fetch Node.js patches
	@cd ${_NODE_WRKSRC} && ${PATCH} -N -s -p1 -i \
		${WRKDIR}/.npm/extra-patch-node.v${_PKGFETCH_NODE_VERSION}.patch

# Adjust V8's hardcoded LOCALBASE path
	@${REINPLACE_CMD} -e 's|/usr/local|${LOCALBASE}|g' \
		${_NODE_WRKSRC}/tools/v8_gypfiles/v8.gyp

# Remove bundled libraries that are provided by ports
	@${RM} -rf ${_NODE_WRKSRC}/deps/ada \
		${_NODE_WRKSRC}/deps/brotli \
		${_NODE_WRKSRC}/deps/cares \
		${_NODE_WRKSRC}/deps/icu-small \
		${_NODE_WRKSRC}/deps/llhttp \
		${_NODE_WRKSRC}/deps/nghttp2 \
		${_NODE_WRKSRC}/deps/npm \
		${_NODE_WRKSRC}/deps/sqlite \
		${_NODE_WRKSRC}/deps/uv \
		${_NODE_WRKSRC}/deps/zlib \
		${_NODE_WRKSRC}/deps/zstd

pre-configure:
# Files that only need %%LOCALBASE%%
	@${REINPLACE_CMD} -e 's|%%LOCALBASE%%|${LOCALBASE}|g' \
		${_LOCALBASE_FILES:S|^|${WRKSRC}/|}

# Files that need several placeholders: one pass per file
	@${REINPLACE_CMD} -e 's|%%LOCALBASE%%|${LOCALBASE}|g' \
		-e 's|%%CC%%|${CC}|g' \
		-e 's|%%CXX%%|${CXX}|g' \
		${WRKSRC}/core/Common/3dParty/v8_89/v8/build/toolchain/gcc_toolchain.gni
	@${REINPLACE_CMD} -e 's|%%CC%%|${CC}|g' \
		-e 's|%%CXX%%|${CXX}|g' \
		${WRKSRC}/core/Common/base.pri
	@${REINPLACE_CMD} -e 's|%%WRKDIR%%|${WRKDIR}|g' \
		-e 's|%%WRKSRC%%|${WRKSRC}|g' \
		-e 's|%%PKGFETCH_NODE_MAJOR_VERSION%%|${_PKGFETCH_NODE_MAJOR}|g' \
		-e 's|%%WWWDIR%%|${WWWDIR}|g' \
		-e 's|%%ETCDIR%%|${ETCDIR}|g' \
		-e 's|%%DS_USERNAME%%|${DS_USERNAME}|g' \
		-e 's|%%DS_GROUPNAME%%|${DS_GROUPNAME}|g' \
		-e 's|%%DS_LOGDIR%%|${DS_LOGDIR}|g' \
		-e 's|%%DS_DBDIR%%|${DS_DBDIR}|g' \
		${WRKSRC}/document-server-package/Makefile
	@${REINPLACE_CMD} -e 's|%%WRKSRC%%|${WRKSRC}|g' \
		-e 's|%%PKGFETCH_NODE_MAJOR_VERSION%%|${_PKGFETCH_NODE_MAJOR}|g' \
		${WRKSRC}/build_tools/scripts/build_server.py
	@${REINPLACE_CMD} -e 's|%%WRKSRC%%|${WRKSRC}|g' \
		${WRKSRC}/build_tools/scripts/build_js.py
	@${REINPLACE_CMD} -e 's|%%OPENSSL_INC%%|${OPENSSLINC}|g' \
		-e 's|%%OPENSSL_LIB%%|${OPENSSLLIB}|g' \
		${WRKSRC}/core/Common/3dParty/openssl/openssl.pri
	@${REINPLACE_CMD} -e 's|%%QT_LIBDIR%%|${QT_LIBDIR}|g' \
		-e 's|%%QT_VERSION%%|${QT6_VERSION}|g' \
		${WRKSRC}/build_tools/tools/freebsd/automate.py
	@${REINPLACE_CMD} -e 's|%%PREFIX%%|${PREFIX}|g' \
		${WRKSRC}/core/Common/3dParty/libxml/config.h

# Convert upstream Linux paths in the FreeBSD configs
	@${REINPLACE_CMD} -e 's|/var/lib/onlyoffice|${DS_DBROOT}|g' \
		-e 's|/var/www/onlyoffice|${WWWDIR}|g' \
		-e 's|/etc/onlyoffice|${ETCDIR}|g' \
		-e 's|/usr/share|${LOCALBASE}/share|g' \
		${WRKSRC}/server/Common/config/production-freebsd.json \
		${WRKSRC}/server/Common/config/development-freebsd.json
	@${RM} ${WRKSRC}/web-apps/build/patches/optipng-bin+5.1.0.patch.orig
	@${RM} ${WRKSRC}/server/Common/sources/utils.js.orig
	@${RM} ${WRKSRC}/server/DocService/sources/DocsCoServer.js.orig
	@${RM} ${WRKSRC}//server/FileConverter/sources/converter.js.orig

# Copy optimized shrinkwrap files from cache repo, overwriting upstream
	@${ECHO_MSG} "Installing package-lock.json / package.json files..."
	@(cd ${WRKDIR}/.npm/package-locks && \
		${FIND} . -type f \( -name package-lock.json -o -name package.json \) | while read f; do \
			rel_path=$${f#./}; \
			target="${WRKSRC}/$${rel_path}"; \
			target_dir=$$(dirname "$$target"); \
			${MKDIR} "$$target_dir"; \
			${CP} "$$f" "$$target"; \
			${ECHO_MSG} "  Installed: $${rel_path}"; \
		done)

	@${ECHO} "# Generated from 'DEPS'" > ${WRKSRC}/core/Common/3dParty/v8_89/v8/build/config/gclient_args.gni
	@${ECHO} "checkout_google_benchmark = false" >> ${WRKSRC}/core/Common/3dParty/v8_89/v8/build/config/gclient_args.gni

pre-build:
# Configure Node using the shared-library configuration adapted from www/nodeXX
	cd ${_NODE_WRKSRC} && ${SETENV} ${CONFIGURE_ENV} \
		CC="${CC}" CXX="${CXX}" ./configure --prefix=${PREFIX} \
		--shared-ada \
		--shared-brotli \
		--shared-cares \
		--shared-ffi \
		--shared-http-parser \
		--shared-libuv \
		--shared-nghttp2 \
		--shared-sqlite \
		--shared-zlib \
		--shared-zstd \
		--with-intl=system-icu \
		--without-npm \
		--v8-disable-temporal-support \
		--openssl-use-def-ca-store \
		--shared-openssl \
		--shared-openssl-includes=${OPENSSLINC} \
		--shared-openssl-libpath=${OPENSSLLIB}

# Remove LOCALBASE from generated include paths before compiling bundled code
	@${FIND} ${_NODE_WRKSRC}/out -type f -print0 | \
		${XARGS} -0 ${REINPLACE_CMD} \
		-e 's|-I${LOCALBASE}/include||g'

# Build Node with the same host compiler environment used by www/nodeXX
	cd ${_NODE_WRKSRC} && ${SETENV} ${MAKE_ENV} \
		CC.host="${CCACHE_BIN} ${CC}" \
		CFLAGS.host="${CFLAGS}" \
		CXX.host="${CCACHE_BIN} ${CXX}" \
		CXXFLAGS.host="${CXXFLAGS}" \
		LDFLAGS.host="${LDFLAGS}" \
		LINK.host="${CXX}" \
		${GMAKE} -j${MAKE_JOBS_NUMBER}

# Verify that the expected Node executable was produced
	@test -x ${_NODE_BINARY}
	@${ECHO_MSG} "===>  Using port-built Node.js: ${_NODE_BINARY}"
	@printf '%s\n' \
		'console.log(process.version, process.platform, process.arch)' \
		> ${WRKDIR}/node-probe.js
	@${_NODE_BINARY} ${WRKDIR}/node-probe.js

# Stage Node headers for node-gyp
	cd ${_NODE_WRKSRC} && ${SETENV} ${MAKE_ENV} \
		${GMAKE} install DESTDIR=${_NODE_INSTALL_PREFIX}

do-build:
	${INSTALL_SCRIPT} ${WRKDIR}/npm ${BINARY_LINKDIR}/npm

	@cd ${WRKSRC}/web-apps/build ; ${SETENV} ${MAKE_ENV} NODE_ENV=production npm install --ignore-scripts
	@cd ${WRKSRC}/web-apps/build && ./node_modules/.bin/patch-package
	@cd ${WRKSRC}/web-apps/build/node_modules/optipng-bin && \
		${SETENV} ${MAKE_ENV} ${_NODE_BINARY} ./lib/install.js optipng-bin

	@cd ${WRKSRC}/sdkjs ; ${SETENV} ${MAKE_ENV} npm install

# During offline builds the install script doesn't run, and must patch for external native addon
	@cd ${WRKSRC}/server/DocService ; ${SETENV} ${MAKE_ENV} NODE_ENV=production npm install --ignore-scripts
	@cd ${WRKSRC}/server/DocService && ./node_modules/.bin/patch-package
	@cd ${WRKSRC}/server/DocService/node_modules/sharp && \
		${SETENV} ${MAKE_ENV} NODE_ENV=production ${_NODE_BINARY} ./install/can-compile && \
		${SETENV} ${MAKE_ENV} node-gyp rebuild && \
		${SETENV} ${MAKE_ENV} NODE_ENV=production ${_NODE_BINARY} ./install/dll-copy

# Install Metrics dependencies and patch statsd for Node 23+ compatibility
# (util.log was removed in Node 23; patch replaces it with console.log)
	@cd ${WRKSRC}/server/Metrics ; ${SETENV} ${MAKE_ENV} NODE_ENV=production npm install --ignore-scripts
	@cd ${WRKSRC}/server/Metrics && ./node_modules/.bin/patch-package

	@${MKDIR} ${WRKSRC}/yao-pkg
	@${CP} ${WRKDIR}/.npm/yao-pkg-package-${MACHINE_ARCH}.json	${WRKSRC}/yao-pkg/package.json
	@${CP} ${WRKDIR}/.npm/yao-pkg-npm-package-lock-${MACHINE_ARCH}.json ${WRKSRC}/yao-pkg/package-lock.json
	@cd ${WRKSRC}/yao-pkg ; ${SETENV} ${MAKE_ENV} npm install

	cd ${WRKSRC}/build_tools/tools/freebsd ; ${SETENV} ${MAKE_ENV} ${PYTHON_CMD} automate.py
	cd ${WRKSRC}/document-server-package ; ${SETENV} ${MAKE_ENV} ${GMAKE} freebsd

do-install:
	cd ${_DS_HOME} && ${COPYTREE_SHARE} . ${STAGEDIR}${WWWDIR}/documentserver
.for script in \
	documentserver-flush-cache \
	documentserver-generate-allfonts \
	documentserver-jwt-status \
	documentserver-pluginsmanager \
	documentserver-prepare4shutdown \
	documentserver-static-gzip \
	documentserver-update-securelink
	${INSTALL_SCRIPT} ${WRKSRC}/document-server-package/common/documentserver/bin/${script} ${STAGEDIR}${PREFIX}/bin/
.endfor

# Ordinary C++ binaries, so INSTALL_PROGRAM is appropriate.
.for f in server/tools/allfontsgen server/tools/allthemesgen server/tools/pluginsmanager \
	server/FileConverter/bin/x2t server/FileConverter/bin/docbuilder
	${INSTALL_PROGRAM} ${_DS_HOME}/${f} ${STAGEDIR}${WWWDIR}/documentserver/${f:H}
.endfor

# pkg-built executables: the pkg payload is appended after the ELF image, so
# they must never be stripped. INSTALL_SCRIPT never strips, no matter what STRIP is.
.for f in npm/json server/DocService/docservice server/Metrics/metrics
	${INSTALL_SCRIPT} ${_DS_HOME}/${f} ${STAGEDIR}${WWWDIR}/documentserver/${f:H}
.endfor

	${INSTALL_LIB} ${_DS_HOME}/server/FileConverter/bin/*.so ${STAGEDIR}${PREFIX}/lib

# install conf
	${MKDIR} ${STAGEDIR}${ETCDIR}/documentserver/supervisor \
		 ${STAGEDIR}${ETCDIR}/documentserver/nginx/includes \
		 ${STAGEDIR}${ETCDIR}/documentserver/logrotate
	${RM} ${WRKSRC}/document-server-package/common/documentserver/config/*-mac.json ${WRKSRC}/document-server-package/common/documentserver/config/*-windows.json
	cd ${WRKSRC}/document-server-package/common/documentserver/supervisor && ${COPYTREE_SHARE} . ${STAGEDIR}${ETCDIR}/documentserver/supervisor "-name *\.conf"
	${INSTALL_DATA} ${WRKDIR}/ds-docservice.conf ${WRKDIR}/ds-metrics.conf \
		${STAGEDIR}${ETCDIR}/documentserver/supervisor
	cd ${WRKSRC}/document-server-package/common/documentserver/logrotate && ${COPYTREE_SHARE} . ${STAGEDIR}${ETCDIR}/documentserver/logrotate "-name *\.conf"
	${INSTALL_DATA} ${WRKSRC}/document-server-package/common/documentserver/nginx/ds-ssl.conf.tmpl ${WRKSRC}/document-server-package/common/documentserver/nginx/ds-ssl.conf
.for f in ds.conf ds-ssl.conf includes/http-common.conf includes/ds-common.conf \
	includes/ds-docservice.conf includes/ds-letsencrypt.conf \
	includes/ds-mime.types.conf
	${INSTALL_DATA} ${WRKSRC}/document-server-package/common/documentserver/nginx/${f} ${STAGEDIR}${ETCDIR}/documentserver/nginx/${f}.sample
.endfor
	${INSTALL_DATA} ${FILESDIR}/ds-cache.conf.sample \
		${STAGEDIR}${ETCDIR}/documentserver/nginx/includes/ds-cache.conf.sample
	cd ${WRKSRC}/document-server-package/common/documentserver/nginx/includes && ${COPYTREE_SHARE} . ${STAGEDIR}${ETCDIR}/documentserver/nginx/includes "-name *\.conf"
	cd ${WRKSRC}/document-server-package/common/documentserver/config && ${COPYTREE_SHARE} . ${STAGEDIR}${ETCDIR}/documentserver
	${INSTALL_DATA} ${FILESDIR}/local.json.sample ${STAGEDIR}${ETCDIR}/documentserver
	${MKDIR} ${STAGEDIR}${ETCDIR}/documentserver/newsyslog.conf.d
	${INSTALL_DATA} ${WRKDIR}/onlyoffice.newsyslog.sample ${STAGEDIR}${ETCDIR}/documentserver/newsyslog.conf.d

# Install arch-specific sharp native binding adjacent to the docservice
# binary.  sharp.js resolves this at runtime via path.dirname(process.execPath).
# Binding is renamed from .node to .node.so to enable proxydeps QA checks
	@${MKDIR} ${STAGEDIR}${_SHARP_INSTALL_DIR}
	${INSTALL_DATA} \
		${WRKSRC}/server/DocService/node_modules/sharp/build/Release/sharp-freebsd-${_SHARP_NODE_ARCH}.node \
		${STAGEDIR}${_SHARP_INSTALL_DIR}/${_SHARP_NODE_FILE}

# create missing dir
	${MKDIR} ${STAGEDIR}${DS_LOGDIR}/docservice \
		 ${STAGEDIR}${DS_LOGDIR}/metrics \
		 ${STAGEDIR}${DS_DBDIR}/App_Data/cache/files \
		 ${STAGEDIR}${DS_DBDIR}/App_Data/docbuilder \
		 ${STAGEDIR}${WWWDIR}/Data \
		 ${STAGEDIR}${WWWDIR}/documentserver/fonts

post-install:
# Remove unwanted files from STAGE
	${RM} ${STAGEDIR}${WWWDIR}/documentserver/server/Common/config/*.bak
	${RM} ${STAGEDIR}${WWWDIR}/documentserver/dictionaries/sl_SI/hyph_sl_SI.dic.bak

# formats@2.5x.svg is generated by grunt-svg-sprite (web-apps/build/sprites/Gruntfile.js) as
# part of the editor-specific deploy phase, which runs after the common deploy step that would
# have copied it to staging via its **/*.svg glob. Copy it manually until fixed upstream.
	${INSTALL_DATA} ${WRKSRC}/web-apps/apps/common/main/resources/img/doc-formats/formats@2.5x.svg \
		${STAGEDIR}${WWWDIR}/documentserver/web-apps/apps/common/main/resources/img/doc-formats/

.include <bsd.port.post.mk>
