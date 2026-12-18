function problema_14_67()
  % Problema 14.67 (Alexander y Sadiku, 3.ª ed., sección 14.8): diseño de un pasabajas activo de 500 Hz y ganancia 0.25.
  % Cf = 0.1 µF elegida; Rf = 1/(ωc Cf) con ωc = 2π·500 y Ri = Rf/0.25.
  Cf = 0.1e-6;   % elegida
  Rf = 1 / (2 * pi * 500 * Cf);
  printf('Cf = %.6g F\n', Cf);
  printf('Rf = %.6g Ω\n', Rf);
  printf('Ri = %.6g Ω\n', Rf / 0.25);
end
