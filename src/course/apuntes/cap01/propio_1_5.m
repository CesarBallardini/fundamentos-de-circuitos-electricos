function propio_1_5()
  % Ejemplo propio 1.5 (apuntes del capítulo 1, sección 1.7): tarifa por bloques.
  % Cargo fijo más cada bloque a su precio; costo medio = factura/consumo; el kWh siguiente cuesta el precio del
  % bloque donde termina el consumo.
  % Resultado de los apuntes: factura de 66.60 dólares, costo medio de 0.1281 dólares/kWh, kWh 521 a 0.08 dólares.
  consumo = 520;                               % kWh
  factura = 8.50;                              % cargo fijo, dólares
  bloques = [150 0.14; 250 0.11; Inf 0.08];    % kWh del bloque, dólares por kWh
  resto = consumo;
  marginal = 0;
  for k = 1:size(bloques, 1)
    energia = min(resto, bloques(k, 1));
    factura = factura + energia * bloques(k, 2);
    resto = resto - energia;
    if energia < bloques(k, 1)   % el bloque donde termina el consumo: ahí cae el kWh siguiente
      marginal = bloques(k, 2);
      break;
    end
  end
  printf('factura = %.6g USD\n', factura);
  printf('costo medio = %.6g USD/kWh\n', factura / consumo);
  printf('costo del kWh 521 = %.6g USD\n', marginal);
end
