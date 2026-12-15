function problema_14_68()
  % Problema 14.68 (Alexander y Sadiku, 3.ª ed., sección 14.8): diseño de un pasaaltas activo de 200 Hz y ganancia 5.
  % Ci = 0.1 µF elegida; Ri = 1/(ωc Ci) con ωc = 2π·200 y Rf = 5Ri.
  Ci = 0.1e-6;   % elegida
  Ri = 1 / (2 * pi * 200 * Ci);
  printf('Ci = %.6g F\n', Ci);
  printf('Ri = %.6g Ω\n', Ri);
  printf('Rf = %.6g Ω\n', 5 * Ri);
end
