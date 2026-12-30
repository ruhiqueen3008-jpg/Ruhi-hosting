package com.githubnext.app

import com.githubnext.app.engine.zip.SafeZipExtractor
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File

class SafeZipExtractorTest {

    @Test
    fun `computeGitBlobSha1 matches canonical git hash-object`() {
        val tmp = File.createTempFile("git-blob-test", ".txt")
        try {
            tmp.writeText("hello world\n", Charsets.UTF_8)
            // Known Git SHA-1 for "blob 12\0hello world\n"
            assertEquals("3b18e512dba79e4c8300dd08aeb37f8e728b8dad", SafeZipExtractor.computeGitBlobSha1(tmp))
        } finally {
            tmp.delete()
        }
    }

    @Test
    fun `isSafeRelativePath blocks zip-slip traversal and deep paths`() {
        assertFalse(SafeZipExtractor.isSafeRelativePath("../secret.txt"))
        assertFalse(SafeZipExtractor.isSafeRelativePath("a/b/../../etc/passwd"))
        assertFalse(SafeZipExtractor.isSafeRelativePath("/etc/passwd"))
        assertTrue(SafeZipExtractor.isSafeRelativePath("src/main/App.kt"))
    }

    @Test
    fun `detectCommonTopFolder identifies redundant wrapper directory`() {
        val wrapped = listOf(
            "my-project-main/README.md",
            "my-project-main/src/App.kt",
            "__MACOSX/._README.md",
        )
        assertEquals("my-project-main", SafeZipExtractor.detectCommonTopFolder(wrapped))

        val flat = listOf("README.md", "src/App.kt")
        assertNull(SafeZipExtractor.detectCommonTopFolder(flat))
    }

    @Test
    fun `isExcludedByDefault filters OS and build junk`() {
        assertTrue(SafeZipExtractor.isExcludedByDefault("__MACOSX/foo.txt"))
        assertTrue(SafeZipExtractor.isExcludedByDefault("project/.DS_Store"))
        assertTrue(SafeZipExtractor.isExcludedByDefault("app/node_modules/pkg/index.js"))
        assertFalse(SafeZipExtractor.isExcludedByDefault("app/src/main/MainActivity.kt"))
    }
}
