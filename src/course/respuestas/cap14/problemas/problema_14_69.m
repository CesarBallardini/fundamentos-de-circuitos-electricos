function problema_14_69()
  % Problema 14.69 (Alexander y Sadiku, 3.ª ed., sección 14.8): diseño de un pasaaltas activo con esquina en 2 kHz.
  % R = 10 kΩ elegida; C = 1/(2π·2 kHz·R) y Rf = (10/4)R.
  R = 10e3;   % elegida
  printf('R = %.6g Ω\n', R);
  printf('C = %.6g F\n', 1 / (2 * pi * 2e3 * R));
  printf('Rf = %.6g Ω\n', 10 / 4 * R);
end
