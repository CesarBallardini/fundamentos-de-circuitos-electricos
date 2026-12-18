function problema_2_47()
  % Problema 2.47 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): un rombo con un conductor.
  % El conductor c-f pone en paralelo 5 || 20 y 6 || 3; luego todo en serie (figura 2.111).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  printf('Rab = %.6g Ω\n', 10 + par([5 20]) + par([6 3]) + 8);
end
