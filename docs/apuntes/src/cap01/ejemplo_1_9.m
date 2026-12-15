function ejemplo_1_9()
  % Ejemplo 1.9 (Alexander y Sadiku, 3.ª ed., sección 1.7, p. 19): una factura de 700 kWh con tarifa por bloques.
  % Cargo fijo más cada bloque a su precio; costo medio = factura/consumo.
  % Respuesta del libro: 72 dólares; costo medio 10.2 centavos/kWh (errata: 72/700 da 10.29).
  consumo = 700;                              % kWh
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
