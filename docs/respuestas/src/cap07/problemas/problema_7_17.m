function problema_7_17()
  % Problema 7.17 (Alexander y Sadiku, 3.ª ed., sección 7.3): respuesta natural de un RL con la fuente apagada.
  i0 = 2;
  tau = 0.25 / (1 + 3);
  vo0 = -1 * i0;
  k = 1 / tau;
  printf('τ = %.6g s\n', tau);
  printf('vo(0+) = %.6g V\n', vo0);
  printf('vo(∞) = %.6g V\n', 0);
  printf('vo(t) = %s V\n', sprintf('$%.4ge^{-%.4gt}$', vo0, k));
  printf('i(t) = %s A\n', sprintf('$%.4ge^{-%.4gt}$', i0, k));
end
