function problema_6_31()
  % Problema 6.31 (Alexander y Sadiku, 3.ª ed., sección 6.3): dos capacitores en paralelo con corriente por tramos.
  % Figura 6.63: v = (1/10 µF) int is por tramos; i1 = 0.6 is e i2 = 0.4 is.
  k1 = 6 / 10; k2 = 4 / 10;    % fracciones de is: C/Ceq
  i = @(k) sprintf('$%gt$ en 0 < t < 1 s; %g en 1 < t < 3 s; $%gt-%g$ en 3 < t < 5 s; 0 después', ...
                   20 * k, 20 * k, 10 * k, 50 * k);
  printf('v(t) = %s kV\n', '$t^2$ en 0 < t < 1 s; $2t-1$ en 1 < t < 3 s; $0.5t^2-5t+15.5$ en 3 < t < 5 s; 3 en t > 5 s');
  printf('i1(t) = %s mA\n', i(k1));
  printf('i2(t) = %s mA\n', i(k2));
end
