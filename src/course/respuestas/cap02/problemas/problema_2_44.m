function problema_2_44()
  % Problema 2.44 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): un conductor que pone resistores en paralelo.
  % El conductor superior pone en paralelo los 20 Ω (figura 2.108).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  printf('Rab = %.6g Ω\n', par([5, par([20 20]) + 10]));
end
