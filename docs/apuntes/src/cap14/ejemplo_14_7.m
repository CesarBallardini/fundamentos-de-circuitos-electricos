function ejemplo_14_7()
  % Ejemplo 14.7 (Alexander y Sadiku, 3.ª ed., sección 14.5, pp. 633–634): un circuito resonante en serie de alta Q.
  % RLC en serie: R = 2 Ω, L = 1 mH, C = 0.4 µF y una fuente de 20 V de pico (figura 14.24).
  % Respuesta del libro: ω0 = 50, ω1 = 49, ω2 = 51 y B = 2 krad/s; Q = 25; I = 10 A en ω0 y 7.071 A en ω1, ω2.
  R = 2;
  L = 1e-3;
  C = 0.4e-6;
  Vm = 20;
  omega0 = 1 / sqrt(L * C);
  raiz = sqrt((R / (2 * L))^2 + 1 / (L * C));
  printf('ω0 = %.6g krad/s\n', omega0 / 1e3);
  printf('ω1 = %.6g krad/s\n', (raiz - R / (2 * L)) / 1e3);
  printf('ω2 = %.6g krad/s\n', (raiz + R / (2 * L)) / 1e3);
  printf('B = %.6g krad/s\n', R / L / 1e3);
  printf('Q = %.6g\n', omega0 * L / R);
  printf('I en ω0 = %.6g A\n', Vm / R);
  printf('I en ω1 y ω2 = %.6g A\n', Vm / (sqrt(2) * R));
end
