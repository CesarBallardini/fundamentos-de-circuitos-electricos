function problema_2_32()
  % Problema 2.32 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): divisor de corriente con cuatro resistores.
  % Los cuatro resistores en paralelo: divisor de corriente (figura 2.96).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  v = 20 * par([10 40 20 30]);   % tensión común, V
  printf('i1 = %.6g A\n', v / 30);
  printf('i2 = %.6g A\n', v / 20);
  printf('i3 = %.6g A\n', v / 40);
  printf('i4 = %.6g A\n', v / 10);
end
