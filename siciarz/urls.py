# Copyright (c) Zbigniew Siciarz 2009-2021.

from debug_toolbar.toolbar import debug_toolbar_urls
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, re_path
from django.views.generic import TemplateView
from pgallery.sitemaps import GallerySitemap, PhotoSitemap

from articles.sitemaps import ArticleSitemap

admin.autodiscover()


urlpatterns = [
    re_path(r"^admin/", admin.site.urls),
    re_path(r"^rosetta/", include("rosetta.urls")),
    re_path(r"^markitup/", include("markitup.urls")),
    re_path(r"^robots\.txt", TemplateView.as_view(template_name="robots.txt")),
    re_path(r"^404/$", TemplateView.as_view(template_name="404.html")),
    re_path(r"^500/$", TemplateView.as_view(template_name="500.html")),
    re_path(
        r"^sitemap\.xml$",
        sitemap,
        {
            "sitemaps": {
                "articles": ArticleSitemap,
                "galleries": GallerySitemap,
                "pgallery": PhotoSitemap,
            }
        },
    ),
    re_path(r"^photos/", include("pgallery.urls", namespace="pgallery")),
    re_path(r"^", include("articles.urls", namespace="articles")),
]
urlpatterns += debug_toolbar_urls()
