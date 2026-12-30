-keepattributes *Annotation*, InnerClasses, Signature, Exceptions
-dontnote kotlinx.serialization.AnnotationsKt
-keepclassmembers class kotlinx.serialization.json.** {
    *** Companion;
}
-keepclasseswithmembers class * {
    kotlinx.serialization.KSerializer serializer(...);
}
-keep,includedescriptorclasses class com.githubnext.**$$serializer { *; }
-keepclassmembers class com.githubnext.** {
    *** Companion;
}

-keepclassmembers,allowshrinking,allowobfuscation interface * {
    @retrofit2.http.* <methods>;
}
-dontwarn okhttp3.**
-dontwarn okio.**

-keep class org.eclipse.jgit.internal.JGitText { *; }
-keep class org.eclipse.jgit.nls.TranslationBundle { *; }
-keep class * extends org.eclipse.jgit.nls.TranslationBundle { *; }
-dontwarn org.eclipse.jgit.**
-dontwarn java.lang.management.**

-keep class net.lingala.zip4j.model.** { *; }
-keepclassmembers class * extends com.google.crypto.tink.shaded.protobuf.GeneratedMessageLite { *; }
