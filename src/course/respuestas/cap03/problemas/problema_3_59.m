function problema_3_59()
  % Problema 3.59 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): el circuito del 3.30 por lazos.
  % LTK en el lazo B; la fuente controlada fija el lazo C (figura 3.79, cruces sin conexión).
  Io = 120/40;   % LTK en el lazo B
  iC = 2*Io;   % la fuente controlada fija la corriente del lazo C
  vo = 80*iC;
  printf('vo = %.6g V\n', vo);
  printf('Io = %.6g A\n', Io);
end
