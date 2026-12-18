--- src/config.rs.orig	2026-11-26 23:01:16 UTC
+++ src/config.rs
@@ -143,7 +143,7 @@ impl OS {
         match self {
             WINDOWS => vec!["windows", "win"],
             MACOS => vec!["macos", "mac"],
-            LINUX => vec!["linux", "gnu/linux"],
+            LINUX => vec!["linux", "gnu/linux", "freebsd"],
         }
     }
 
