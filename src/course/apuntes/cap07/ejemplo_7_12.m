function ejemplo_7_12()
  % Ejemplo 7.12 (Alexander y Sadiku, 3.ª ed., sección 7.6, p. 282): inductor cuando se abre el puente de un resistor.
  % Respuesta del libro: i(t) = 2 + 3e^(−15t) A para t > 0.
  L = 1 / 3;
  i0 = 10 / 2;
  i_inf = 10 / (2 + 3);
  tau = L / (2 + 3);
  printf('i(0) = %.6g A\n', i0);
  printf('i(∞) = %.6g A\n', i_inf);
  printf('τ = %.6g s\n', tau);
  printf('i(t) = %s A\n', sprintf('$%.4g + %.4ge^{-%.4gt}$', i_inf, i0 - i_inf, 1 / tau));
end
