function problema_6_46()
  % Problema 6.46 (Alexander y Sadiku, 3.ª ed., sección 6.4): energía en cd de un capacitor y un inductor.
  % Figura 6.69 en cd: inductor en corto, capacitor abierto; divisor de corriente entre 4 y 2 Ohm.
  iL = 3 * 4 / (4 + 2);   % A
  vC = 0;                 % V
  printf('vC = %.6g V\n', vC);
  printf('iL = %.6g A\n', iL);
  printf('wC = %.6g J\n', 0.5 * 2 * vC^2);
  printf('wL = %.6g J\n', 0.5 * 0.5 * iL^2);
end
