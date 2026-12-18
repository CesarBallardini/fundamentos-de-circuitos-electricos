function ejemplo_14_16()
  % Ejemplo 14.16 (Alexander y Sadiku, 3.ª ed., sección 14.10, pp. 654–655): un resonante en serie barrido por década.
  % ω0 = 1/√(LC) con L = 10 mH y C = 4 µF (figura 14.55).
  % Respuesta del libro: ω0 = 5 krad/s y f0 = 795.8 Hz.
  L = 10e-3;
  C = 4e-6;
  omega0 = 1 / sqrt(L * C);
  printf('ω0 = %.6g krad/s\n', omega0 / 1e3);
  printf('f0 = %.6g Hz\n', omega0 / (2 * pi));
end
