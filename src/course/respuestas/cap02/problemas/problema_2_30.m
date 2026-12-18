function problema_2_30()
  % Problema 2.30 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): resistencia equivalente de una escalera.
  % Reducción desde el extremo: 6 + 2 || 8 (figura 2.94).
  Req = 6 + 1 / (1/2 + 1/(6 + 2));   % 6 + 2 || 8
  printf('Req = %.6g Ω\n', Req);
end
