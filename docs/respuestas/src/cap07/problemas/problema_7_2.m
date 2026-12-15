function problema_7_2()
  % Problema 7.2 (Alexander y Sadiku, 3.ª ed., sección 7.2): constante de tiempo de un RC.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  RTh = 12 + par([120, 80]);
  tau = RTh * 0.5e-3;
  printf('RTh = %.6g Ω\n', RTh);
  printf('τ = %.6g ms\n', tau * 1e3);
end
