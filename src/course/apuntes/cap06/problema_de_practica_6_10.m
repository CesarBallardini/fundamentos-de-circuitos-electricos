function problema_de_practica_6_10()
  % Problema de práctica 6.10 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 230): energía almacenada en cd.
  % Figura 6.28 en cd: divisor de corriente entre 3 Ω y 1 Ω.
  % Respuesta del libro: 3 V, 3 A, 9 J, 1.125 J.
  iL = 4 * 3 / (3 + 1);   % A, divisor de corriente: inductor en corto, capacitor abierto
  vC = 1 * iL;            % V, tensión del resistor de 1 Ω
  printf('vC = %.6g V\n', vC);
  printf('iL = %.6g A\n', iL);
  printf('wC = %.6g J\n', 0.5 * 2 * vC^2);
  printf('wL = %.6g J\n', 0.5 * 0.25 * iL^2);
end
