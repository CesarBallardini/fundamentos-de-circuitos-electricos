function problema_11_66()
  % Problema 11.66 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia de la carga de un inversor.
  % Vo = −Vs Zf/Zi; I = Vo/(6 − j2) kΩ; P = |I|²·6 kΩ.
  Vs = 4 * exp(1i * deg2rad(45));          % V rms
  Zi = (4 + 3i) * 1e3; Zf = (2 + 4i) * 1e3;   % Ω
  Vo = -Vs * Zf / Zi;
  I = Vo / ((6 - 2i) * 1e3);
  printf('P 6 kΩ = %.6g W\n', abs(I)^2 * 6e3);
end
