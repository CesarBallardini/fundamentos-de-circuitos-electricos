function problema_2_35()
  % Problema 2.35 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): un cable entre dos divisores.
  % El cable une los puntos medios: (70 || 30) en serie con (20 || 5); LCK (figura 2.99).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  Vo = 50 * par([20 5]) / (par([70 30]) + par([20 5]));
  Io = (50 - Vo) / 70 - Vo / 20;   % LCK en el punto medio del divisor de 70 Ω y 20 Ω
  printf('Vo = %.6g V\n', Vo);
  printf('Io = %.6g A\n', Io);
end
