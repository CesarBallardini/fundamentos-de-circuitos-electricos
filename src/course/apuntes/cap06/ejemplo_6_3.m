function ejemplo_6_3()
  % Ejemplo 6.3 (Alexander y Sadiku, 3.ª ed., sección 6.2, pp. 220–221): la tensión a partir de la corriente.
  % i = 6 exp(-3000 t) mA en 2 µF, v(0) = 0: v = (1/C) int_0^t i = 1 - exp(-3000 t) V.
  % Respuesta del libro: v = 1 − e^(−3000t) V.
  C = 2e-6;                          % F
  i = @(t) 6e-3 * exp(-3000 * t);    % A
  v_final = 6e-3 / 3000 / C;         % carga total / C
  v_1ms = integral(i, 0, 1e-3) / C;
  printf('v(t) = %s V\n', '$1-e^{-3000t}$');
  printf('v final = %.6g V\n', v_final);
  printf('v(1 ms) = %.6g V\n', v_1ms);
end
