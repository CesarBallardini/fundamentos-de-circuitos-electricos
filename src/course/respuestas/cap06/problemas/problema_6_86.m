function problema_6_86()
  % Problema 6.86 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): tensión de un motor modelado con R y L.
  % i = 2t exp(-10t) A en 12 Ohm + 200 mH: v = R i + L di/dt = (0.4 + 20t) exp(-10t) V.
  R = 12; L = 0.2;           % Ohm, H
  a = L * 2;                 % V
  b = R * 2 - L * 2 * 10;    % V/s
  printf('v(t) = %s V\n', sprintf('$(%g+%gt)e^{-10t}$', a, b));
end
