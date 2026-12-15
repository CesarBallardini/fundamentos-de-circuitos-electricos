function problema_6_40()
  % Problema 6.40 (Alexander y Sadiku, 3.ª ed., sección 6.4): tensión de un inductor con corriente trapezoidal.
  % Figura 6.66 sobre 5 mH: v = L di/dt con la pendiente de cada tramo.
  t = [0 2e-3 4e-3 6e-3];          % s
  i = [0 10 10 0];                 % A
  v = 5e-3 * diff(i) ./ diff(t);   % V en cada tramo
  printf('v(1 ms) = %.6g V\n', v(1));
  printf('v(3 ms) = %.6g V\n', v(2));
  printf('v(5 ms) = %.6g V\n', v(3));
end
