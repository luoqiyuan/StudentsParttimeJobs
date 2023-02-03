from django.contrib.auth import logout, authenticate, login
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView
from django.views.generic import DetailView, ListView, UpdateView

from accounts.forms import LoginForm, UserRegistrationForm, ChangePasswordForm, UpdateEmployer, \
    UploadImageForm, CreateResumeForm, UpdateCandidateForm, CreateJobForm
from accounts.models import UserInfo, Resume, Job, Contact

