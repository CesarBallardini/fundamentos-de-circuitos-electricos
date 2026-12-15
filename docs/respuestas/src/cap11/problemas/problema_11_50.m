function problema_11_50()
  % Problema 11.50 (Alexander y Sadiku, 3.ª ed., sección 11.6): impedancia de tres cargas a partir de sus potencias.
  % Z = Vrms²/S* con la tensión; Z = S/Irms² con la corriente.
  Sa = complex(1000, -1000 * tan(acos(0.8)));   % adelantado: Q < 0
  Sb = complex(1500, 2000);
  Sc = 4500 * exp(1i * deg2rad(60));
  printf('a) Z = %.6g%+.6gj Ω\n', real(220^2 / conj(Sa)), imag(220^2 / conj(Sa)));
  printf('b) Z = %.6g%+.6gj Ω\n', real(Sb / 12^2), imag(Sb / 12^2));
  printf('c) Z = %.6g%+.6gj Ω\n', real(120^2 / conj(Sc)), imag(120^2 / conj(Sc)));
end
