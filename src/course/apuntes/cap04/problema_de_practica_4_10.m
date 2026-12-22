function problema_de_practica_4_10()
  % Problema de práctica 4.10 (Alexander y Sadiku, 3.ª ed., sección 4.5, p. 145): resistencia de Thevenin negativa.
  % LCK en x, en el supernodo {p, a} con 1 A inyectado en a, y vp − va = 4vx (figura 4.36).
  % Respuesta del libro: VTh = 0 V, RTh = −7.5 Ω.
  G = [1/5 + 1/10, -1/10, 0;      % nodo x: vx/5 + (vx − vp)/10 = 0
       -1/10,       1/10, 1/15;   % supernodo {p, a}: (vp − vx)/10 + va/15 = ip
       -4,          1,   -1];     % fuente controlada: vp − va = 4vx
  x0 = G \ [0; 0; 0];
  x1 = G \ [0; 1; 0];
  printf('VTh = %.6g V\n', x0(3) + 0);   % + 0 convierte −0 en 0
  printf('RTh = %.6g Ω\n', x1(3) - x0(3));
end
