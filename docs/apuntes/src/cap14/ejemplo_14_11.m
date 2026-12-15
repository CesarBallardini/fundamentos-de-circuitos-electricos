function ejemplo_14_11()
  % Ejemplo 14.11 (Alexander y Sadiku, 3.ª ed., sección 14.7, p. 642): diseño de un rechazabanda RLC en serie.
  % B = R/L con B = 2π·100 rad/s y ω0 = 1/√(LC) con ω0 = 2π·200 rad/s; R = 150 Ω.
  % Respuesta del libro: L = 0.2387 H y C = 2.653 µF.
  R = 150;
  B = 2 * pi * 100;
  omega0 = 2 * pi * 200;
  L = R / B;
  printf('L = %.6g H\n', L);
  printf('C = %.6g µF\n', 1 / (omega0^2 * L) * 1e6);
end
