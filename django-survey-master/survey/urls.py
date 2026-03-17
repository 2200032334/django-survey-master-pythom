from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from .views import auth, survey, landing
from django.contrib.auth import views as auth_views

urlpatterns = [
    path("", landing, name="landing"),
    path("login/", auth.login, name="login"),
    path("signup/", auth.signup, name="signup"),
    path("surveys/", survey.survey_list, name="survey-list"),
    path("surveys/<int:pk>/", survey.detail, name="survey-detail"),
    path("surveys/create/", survey.create, name="survey-create"),
    path("surveys/<int:pk>/delete/", survey.delete, name="survey-delete"),
    path("surveys/<int:pk>/edit/", survey.edit, name="survey-edit"),
    path("surveys/<int:pk>/question/", survey.question_create, name="survey-question-create"),
    path("surveys/<int:survey_pk>/question/<int:question_pk>/option/",
         survey.option_create,
         name="survey-option-create"),
    path("surveys/<int:pk>/start/", survey.start, name="survey-start"),
    path("surveys/<int:survey_pk>/submit/<int:sub_pk>/", survey.submit, name="survey-submit"),
    path("surveys/<int:pk>/thanks/", survey.thanks, name="survey-thanks"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),  # Logout path

    path("admin/", admin.site.urls),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

if settings.DEBUG:
    import debug_toolbar
    urlpatterns = [
        path("__debug__/", include(debug_toolbar.urls)),
    ] + urlpatterns
