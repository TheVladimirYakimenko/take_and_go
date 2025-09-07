from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import login, logout, get_user_model
from django.shortcuts import redirect
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from . import forms


class Personal(LoginRequiredMixin, UpdateView):
    template_name = 'users/lk.html'
    model = get_user_model()
    form_class = forms.EditProfileForm
    success_url = reverse_lazy('lk')


    def get_object(self):
        return self.request.user
    
    def form_valid(self, form):
        if 'delete_avatar' in self.request.POST:
            if form.instance.avatar:
                form.instance.avatar.delete(save=False)
                form.instance.avatar = None
        return super().form_valid(form)


class Login(LoginView):
    form_class = forms.LoginForm
    template_name = 'users/login.html'


def logout_user(request):
    logout(request)
    return redirect("login")



class Register(CreateView):
    form_class = forms.RegisterForm
    template_name = 'users/registration.html'
    success_url = reverse_lazy('lk')
    
    def form_valid(self, form):
        self.object = form.save()
        login(self.request, self.object)
        return redirect(self.get_success_url())


class ChangePassword(PasswordChangeView):
    form_class = forms.ChangePasswordForm
    template_name = 'users/change_password.html'
    success_url = reverse_lazy('lk')


class ResetPassword(PasswordResetView):
    template_name = 'users/reset_password.html'


class ResetPasswordDone(PasswordResetDoneView):
    template_name = 'users/reset_password_done.html'


class ResetPasswordConfirm(PasswordResetConfirmView):
    template_name = 'users/reset_password_confirm.html'


class ResetPasswordComplete(PasswordResetCompleteView):
    template_name = 'users/reset_password_complete.html'


class DeleteUser(DeleteView):
    model = get_user_model()
    template_name = 'users/delete_user.html'
    success_url = reverse_lazy('lk')

    def get_object(self):
        return self.request.user