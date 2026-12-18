function ejemplo_3_12()
  % Ejemplo 3.12 (Alexander y Sadiku, 3.ª ed., sección 3.9, p. 110): un transistor con el emisor a tierra.
  % LTK en el lazo de entrada, IC = β IB y LTK en el de salida (figura 3.41).
  % Respuesta del libro: IB = 165 μA, IC = 8.25 mA, vo = 5.175 V.
  beta = 50;
  IB = (4 - 0.7)/20e3;   % lazo de entrada, A
  IC = beta*IB;
  vo = 6 - 100*IC;   % lazo de salida
  printf('IB = %.6g μA\n', IB*1e6);
  printf('IC = %.6g mA\n', IC*1e3);
  printf('vo = %.6g V\n', vo);
end
