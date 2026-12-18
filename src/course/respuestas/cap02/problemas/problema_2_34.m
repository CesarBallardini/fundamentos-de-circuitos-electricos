function problema_2_34()
  % Problema 2.34 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): resistencia vista por una fuente y su potencia.
  % Reducción desde el extremo; p = V^2/Req (figura 2.98).
  par = @(r) 1 / sum(1 ./ r);   % resistores en paralelo: par([R1 R2 ...])
  Req = 20 + par([40, 8 + 12 + par([40, 10 + 20 + 10])]);
  printf('Req = %.6g Ω\n', Req);
  printf('p = %.6g W\n', 12^2 / Req);
end
