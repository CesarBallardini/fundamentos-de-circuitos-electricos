function ejemplo_7_17()
  % Ejemplo 7.17 (Alexander y Sadiku, 3.ª ed., sección 7.8, pp. 289–290): respuesta de escalón de un RL, simulada.
  % Respuesta del libro: i(t) = 2(1 − e^(−2t)) A, la curva de la simulación.
  i_inf = 6 * 2 / (2 + 4);
  tau = 3 / (2 + 4);
  printf('i(∞) = %.6g A\n', i_inf);
  printf('τ = %.6g s\n', tau);
  printf('i(t) = %s A\n', sprintf('$%.4g(1 - e^{-%.4gt})$', i_inf, 1 / tau));
end
