function problema_7_47()
  % Problema 7.47 (Alexander y Sadiku, 3.ª ed., sección 7.5): fuentes de corriente que se encienden en t = 0 y en t = 1.
  tau = (2 + 8) * 0.1;
  v_inf1 = 3 * 8;
  v1 = v_inf1 * (1 - exp(-1 / tau));
  v_inf2 = 3 * 2 + 3 * 8;
  printf('τ = %.6g s\n', tau);
  printf('v(t), 0 < t < 1 = %s V\n', sprintf('$%.4g - %.4ge^{-t}$', v_inf1, v_inf1));
  printf('v(1) = %.6g V\n', v1);
  printf('v(t), t > 1 = %s V\n', sprintf('$%.4g - %.4ge^{-(t-1)}$', v_inf2, v_inf2 - v1));
end
