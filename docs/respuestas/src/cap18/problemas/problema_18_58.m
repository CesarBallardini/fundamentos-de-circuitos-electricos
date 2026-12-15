function problema_18_58()
  % Problema 18.58 (Alexander y Sadiku, 3.ª ed., sección 18.7): frecuencias de una señal de AM.
  % Señal de AM 10(1 + 4 cos 200πt) cos(π×10⁴ t).
  % Planteo: ωc = π×10⁴ rad/s (fc = 5 kHz) y ωm = 200π rad/s (fm = 100 Hz); las laterales están en fc ∓ fm.
  fc = pi * 1e4 / (2 * pi);   % Hz, de ωc = π×10⁴ rad/s
  fm = 200 * pi / (2 * pi);   % Hz, de ωm = 200π rad/s
  printf('portadora = %.6g Hz\n', fc);
  printf('banda lateral inferior = %.6g Hz\n', fc - fm);
  printf('banda lateral superior = %.6g Hz\n', fc + fm);
end
