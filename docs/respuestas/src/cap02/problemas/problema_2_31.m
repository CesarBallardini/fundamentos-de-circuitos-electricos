function problema_2_31()
  % Problema 2.31 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): corrientes de un paralelo de tres resistores.
  % Reducción serie-paralelo; ley de Ohm en cada rama (figura 2.95).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  Rp = par([4 1 2]);
  i1 = 40 / (3 + Rp);
  v = i1 * Rp;   % tensión del paralelo
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', v / 4);
  printf('i3 = %.6g A\n', v / 1 + v / 2);
  printf('i4 = %.6g A\n', v / 1);
  printf('i5 = %.6g A\n', v / 2);
end
