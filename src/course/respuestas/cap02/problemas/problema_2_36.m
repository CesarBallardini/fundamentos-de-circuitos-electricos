function problema_2_36()
  % Problema 2.36 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): reducción y divisores de tensión.
  % Reducción serie-paralelo y divisores de tensión (figura 2.100).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  R_B = par([20, 50 + 30]);
  R_A = par([25 + par([60 20]), 24 + R_B]);
  i = 15 / (10 + R_A);
  v_A = i * R_A;
  v_B = v_A * R_B / (24 + R_B);
  printf('i = %.6g A\n', i);
  printf('Vo = %.6g V\n', v_B * 30 / 80);
end
