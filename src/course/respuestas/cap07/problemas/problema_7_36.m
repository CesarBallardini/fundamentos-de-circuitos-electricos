function problema_7_36()
  % Problema 7.36 (Alexander y Sadiku, 3.ª ed., sección 7.4): dos ecuaciones diferenciales con escalón.
  vp_a = 1; A_a = 0 - 1;          % particular y constante de a)
  vp_b = -3; A_b = -6 - (-3);     % particular y constante de b)
  printf('a) v(t) = %s\n', strrep(sprintf('$%.4g - %.4ge^{-t}$', vp_a, -A_a), ' 1e', ' e'));
  printf('b) v(t) = %s\n', sprintf('$%.4g - %.4ge^{t/2}$', vp_b, -A_b));
end
