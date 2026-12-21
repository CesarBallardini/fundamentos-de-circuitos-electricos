function propio_3_7()
  % Ejemplo propio 3.7 (apuntes del capítulo 3, sección 3.9): amplificador con resistor de emisor.
  % LTK en el lazo de entrada con IE = (1 + β) IB, IC = β IB, VE = RE IE y VC = VCC − RC IC.
  % Resultado de los apuntes: IB = 21.39 μA, IC = 2.139 mA, IE = 2.161 mA; VB = 2.861 V, VE = 2.161 V,
  % VC = 7.721 V, VCE = 5.561 V.
  beta = 100;
  RB = 100e3; RE = 1e3; RC = 2e3;
  IB = (5 - 0.7)/(RB + (1 + beta)*RE);   % lazo de entrada, A
  IC = beta*IB;
  IE = (1 + beta)*IB;
  VE = RE*IE;
  VC = 12 - RC*IC;
  printf('IB = %.6g μA\n', IB*1e6);
  printf('IC = %.6g mA\n', IC*1e3);
  printf('IE = %.6g mA\n', IE*1e3);
  printf('VB = %.6g V\n', VE + 0.7);
  printf('VE = %.6g V\n', VE);
  printf('VC = %.6g V\n', VC);
  printf('VCE = %.6g V\n', VC - VE);
end
