function problema_6_66()
  % Problema 6.66 (Alexander y Sadiku, 3.ª ed., sección 6.5): tensión y corriente del mismo módulo.
  % L di/dt = -i con i(0) = 2 A: i = 2 exp(-t/L).
  L = 20e-3;   % H
  printf('i(t) = %s A\n', sprintf('$%ge^{-%gt}$', 2, 1 / L));
end
