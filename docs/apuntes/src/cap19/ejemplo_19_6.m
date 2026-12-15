function ejemplo_19_6()
  % Ejemplo 19.6 (Alexander y Sadiku, 3.ª ed., sección 19.4, p. 861): equivalente de Thevenin a la salida de una red h.
  red = ecuaciones_h([1e3 -2; 10 200e-6]);
  x = [red; 1 40 0 0; 0 0 0 1] \ [0; 0; 60; 0];   % salida abierta (I2 = 0)
  printf('ZTh = %.6g Ω\n', real(zsal(red, 40)));
  printf('VTh = %.6g V\n', real(x(3)));
end

function red = ecuaciones_h(h)
  % Las dos ecuaciones de una red h como filas de coeficientes de (V1, I1, V2, I2), igualadas a 0.
  red = [1 -h(1, 1) -h(1, 2) 0; 0 -h(2, 1) -h(2, 2) 1];
end

function x = cargada(red, vs, zs, zl)
  % (V1, I1, V2, I2) de la red con la fuente vs y zs en el puerto 1 y la carga zl en el puerto 2.
  x = [red; 1 zs 0 0; 0 0 1 zl] \ [0; 0; vs; 0];
end

function z = zsal(red, zs)
  % Impedancia vista desde el puerto 2 con la fuente anulada (zs en el puerto 1): V2 con 1 A en el puerto 2.
  x = [red; 1 zs 0 0; 0 0 0 1] \ [0; 0; 0; 1];
  z = x(3);
end
