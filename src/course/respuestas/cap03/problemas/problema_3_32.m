function problema_3_32()
  % Problema 3.32 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres fuentes de tensión que fijan los nodos.
  % Las tres fuentes de tensión fijan los nodos (figura 3.81).
  v2 = 12;   % fuente de 12 V
  v1 = v2 - 10;   % fuente de 10 V
  v3 = v2 - 20;   % fuente de 20 V
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
