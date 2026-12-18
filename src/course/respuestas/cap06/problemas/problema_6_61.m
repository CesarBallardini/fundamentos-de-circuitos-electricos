function problema_6_61()
  % Problema 6.61 (Alexander y Sadiku, 3.ª ed., sección 6.5): divisor inductivo de corriente.
  % Figura 6.83: is = 3 exp(-t) mA sobre 20 mH || (4 + 6 mH); divisor de corriente y vo = Leq dis/dt.
  paralelo = @(L) 1 / sum(1 ./ L);   % inductores en paralelo: paralelo([L1 L2 ...])
  Leq = paralelo([20e-3, 4e-3 + 6e-3]);   % H
  k1 = 10 / 30; k2 = 20 / 30;             % fracciones de is
  vo = Leq * -3e-3 * 1e6;                 % µV, coeficiente de exp(-t)
  i1 = k1 * 3e-3 * exp(-1);               % A en t = 1 s (k1 3 = 1 mA)
  printf('a) Leq = %.6g mH\n', Leq * 1e3);
  printf('a) i1(t) = %s mA\n', '$e^{-t}$');
  printf('a) i2(t) = %s mA\n', sprintf('$%ge^{-t}$', 3 * k2));
  printf('b) vo(t) = %s µV\n', sprintf('$%ge^{-t}$', vo));
  printf('c) w 20 mH (1 s) = %.6g nJ\n', 0.5 * 20e-3 * i1^2 * 1e9);
end
