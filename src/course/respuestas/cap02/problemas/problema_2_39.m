function problema_2_39()
  % Problema 2.39 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): dos redes con conductores que unen nodos.
  % Se identifican los nodos que unen los conductores y se reduce serie-paralelo (figura 2.103), en kΩ.
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  printf('a) Req = %.6g kΩ\n', par([par([2 1]) + 2, 1]));
  printf('b) Req = %.6g kΩ\n', par([4, 6 + par([12 12])]));
end
