function ejemplo_7_10()
  % Ejemplo 7.10 (Alexander y Sadiku, 3.ª ed., sección 7.5, p. 277): capacitor que pasa de una fuente a otra.
  % Posición A: divisor 3 kΩ–5 kΩ de 24 V; posición B: 30 V por 4 kΩ; C = 0.5 mF.
  % Respuesta del libro: v(t) = 30 − 15e^(−0.5t) V; v(1) = 20.902 V y v(4) = 27.97 V.
  C = 0.5e-3;
  v0 = 24 * 5e3 / (3e3 + 5e3);
  v_inf = 30;
  tau = 4e3 * C;
  v = @(t) v_inf + (v0 - v_inf) * exp(-t / tau);
  printf('v(0) = %.6g V\n', v0);
  printf('v(∞) = %.6g V\n', v_inf);
  printf('τ = %.6g s\n', tau);
  printf('v(t) = %s V\n', sprintf('$%.4g - %.4ge^{-%.4gt}$', v_inf, v_inf - v0, 1 / tau));
  printf('v(1) = %.6g V\n', v(1));
  printf('v(4) = %.6g V\n', v(4));
end
