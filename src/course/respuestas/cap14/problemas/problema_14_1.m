function problema_14_1()
  % Problema 14.1 (Alexander y Sadiku, 3.ª ed., sección 14.2): pasaaltas RC con la salida en R.
  % H = jωRC/(1 + jωRC) = x/(1 + x), con x = jω/ω0 y ω0 = 1/RC.
  num = [1 0];   % en potencias decrecientes de x = jω/ω0
  den = [1 1];
  printf('H(ω) = %s\n', '$\frac{j\omega/\omega_0}{1 + j\omega/\omega_0}$');
  printf('H(0) = %.6g\n', num(end) / den(end));
  printf('H(∞) = %.6g\n', num(1) / den(1));
end
