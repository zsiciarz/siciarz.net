import os

from django.contrib.staticfiles.storage import ManifestStaticFilesStorage
from django.core.files.storage import FileSystemStorage


class HashedStaticFilesStorage(ManifestStaticFilesStorage):
    """Content-hashed static files that also allow URLs of directories.

    django-markitup asks the storage for the URLs of whole directories
    (MARKITUP_SET, MARKITUP_SKIN) and its JavaScript appends file names to
    them. Only files are in the manifest, so a hashed lookup would raise
    ValueError on every page; serve directory URLs unhashed instead.
    """

    def url(self, name, force=False):
        if name and os.path.isdir(self.path(name)):
            return FileSystemStorage.url(self, name)
        return super().url(name, force)
