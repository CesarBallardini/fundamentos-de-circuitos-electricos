function problema_2_23()
  % Problema 2.23 (Alexander y Sadiku, 3.ª ed., sección 2.4): reducción serie-paralelo y divisores.
  % Reducción serie-paralelo y divisores en la figura 2.87.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  r_B = par([4 + par([3 6]), 1.2 + par([8 12])]);   % vista desde B
  v_A = 6 * par([2, 1 + r_B]);
  i_1 = v_A / (1 + r_B);                           % por el 1 Ω
  v_B = v_A - i_1;
  v_C = v_B * par([8 12]) / (1.2 + par([8 12]));
  printf('vx = %.6g V\n', i_1 * 1);
  printf('p 12 Ω = %.6g W\n', v_C^2 / 12);
end
