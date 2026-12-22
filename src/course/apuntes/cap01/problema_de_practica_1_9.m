function problema_de_practica_1_9()
  % Problema de práctica 1.9 (Alexander y Sadiku, 3.ª ed., sección 1.7, p. 19): costo medio de un mes de 400 kWh.
  % La tarifa del ejemplo 1.9: cargo fijo más cada bloque a su precio; costo medio = factura/consumo.
  % Respuesta del libro: 13.5 centavos/kWh.
  consumo = 400;                              % kWh
  factura = 12;                               % cargo fijo, dólares
  bloques = [100 0.16; 200 0.10; Inf 0.06];   % kWh del bloque, dólares por kWh
  resto = consumo;
  for k = 1:size(bloques, 1)
    energia = min(resto, bloques(k, 1));
    factura = factura + energia * bloques(k, 2);
    resto = resto - energia;
  end
  printf('factura = %.6g USD\n', factura);
  printf('costo medio = %.6g centavos/kWh\n', factura / consumo * 100);
end
