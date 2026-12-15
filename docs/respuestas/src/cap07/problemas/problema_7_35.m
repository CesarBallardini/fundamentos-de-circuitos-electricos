function problema_7_35()
  % Problema 7.35 (Alexander y Sadiku, 3.ª ed., sección 7.4): dos ecuaciones diferenciales homogéneas.
  v0 = -1; s_a = -2;      % dv/dt = -2v
  i0 = 2; s_b = 3 / 2;    % di/dt = (3/2)i
  printf('a) v(t) = %s V\n', strrep(sprintf('$%.4ge^{%.4gt}$', v0, s_a), '$-1e', '$-e'));
  printf('b) i(t) = %s\n', sprintf('$%.4ge^{%.4gt}$', i0, s_b));
end
