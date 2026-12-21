function problema_de_practica_3_12()
  % Problema de práctica 3.12 (Alexander y Sadiku, 3.ª ed., sección 3.9, p. 110): transistor con resistor de emisor.
  % LTK en el lazo de entrada con IE = (1 + β) IB, IC = β IB y LTK en el de salida (figura 3.42).
  % Respuesta del libro: vo = 2.876 V, VCE = 1.984 V (errata: debe decir VCE = 2.005 V).
  beta = 100;
  IB = (5 - 0.7)/(10e3 + (1 + beta)*200);   % lazo de entrada, A
  IC = beta*IB;
  vo = 200*(1 + beta)*IB;   % tensión del resistor de emisor
  VCE = 12 - 500*IC - vo;   % lazo de salida
  printf('IB = %.6g μA\n', IB*1e6);
  printf('IC = %.6g mA\n', IC*1e3);
  printf('vo = %.6g V\n', vo);
  printf('VCE = %.6g V\n', VCE);
end
