# --------------------CAMBIO DE CONTRASEÑA -------------------------
# Vista personalizada para cambio de contraseña.
class CustomPasswordChangeView(PasswordChangeView):
    template_name = 'password/password.html'
    success_url = reverse_lazy('password_change_done')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context

# --------------------FIN DE CAMBIO DE CONTRASEÑA ---
#urls.py
path('change-password/', login_required(CustomPasswordChangeView.as_view()), name='password_change'),
path('change-password/done/', login_required(PasswordChangeDoneView.as_view(template_name='password/exito.html')), name='password_change_done'),