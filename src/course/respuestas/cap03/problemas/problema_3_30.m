function problema_3_30()
  % Problema 3.30 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): dos fuentes controladas y cruces sin conexión.
  % LTK en el lazo 40 Ω–120 V y LCK en vo (figura 3.79, cruces sin conexión).
  Io = 120/40;   % LTK en el lazo del 40 Ω y la fuente de 120 V
  vo = 80*2*Io;   % LCK en vo
  printf('vo = %.6g V\n', vo);
  printf('Io = %.6g A\n', Io);
end
