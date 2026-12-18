function problema_7_80()
  % Problema 7.80 (Alexander y Sadiku, 3.ª ed., sección 7.8): una llave que divide el circuito en dos mitades.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  iL0 = 30 / 10;              % el inductor pone en cortocircuito 5 Ω y 6 Ω
  i1_despues = 30 / (10 + 5);
  R = par([6, 3]);
  vo0 = -R * iL0;
  tau = 4 / R;
  printf('a) i1(0−) = %.6g A\n', 0);
  printf('a) i2(0−) = %.6g A\n', 0);
  printf('a) vo(0−) = %.6g V\n', 0);
  printf('a) i1(0+) = %.6g A\n', i1_despues);
  printf('a) i2(0+) = %.6g A\n', vo0 / 6);
  printf('a) vo(0+) = %.6g V\n', vo0);
  printf('b) τ = %.6g s\n', tau);
  printf('b) iL(t) = %s A\n', sprintf('$%.4ge^{-t/%.4g}$', iL0, tau));
  printf('c) i1(∞) = %.6g A\n', i1_despues);
  printf('c) i2(∞) = %.6g A\n', 0);
  printf('c) vo(∞) = %.6g V\n', 0);
end
