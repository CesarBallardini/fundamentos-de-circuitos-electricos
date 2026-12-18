function problema_3_5()
  % Problema 3.5 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres ramas en paralelo con fuentes.
  % LCK en el nodo superior (figura 3.54).
  vo = (30/2e3 + 20/5e3) / (1/2e3 + 1/5e3 + 1/4e3);   % LCK en el nodo superior
  printf('vo = %.6g V\n', vo);
end
