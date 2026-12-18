function problema_7_37()
  % Problema 7.37 (Alexander y Sadiku, 3.ª ed., sección 7.4): circuito descrito por su ecuación diferencial.
  tau = 4; v_inf = 10; v0 = 2;
  printf('a) τ = %.6g s\n', tau);
  printf('b) v(∞) = %.6g V\n', v_inf);
  printf('c) v(t) = %s V\n', sprintf('$%.4g - %.4ge^{-t/%.4g}$', v_inf, v_inf - v0, tau));
end
