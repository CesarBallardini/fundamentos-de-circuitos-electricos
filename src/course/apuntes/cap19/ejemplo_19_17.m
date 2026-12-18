function ejemplo_19_17()
  % Ejemplo 19.17 (Alexander y Sadiku, 3.ª ed., sección 19.9, p. 883): amplificador de emisor común.
  red = ecuaciones_h([1e3 2.5e-4; 50 20e-6]);
  x = cargada(red, 3.2e-3, 800, 1200);   % Vs = 3.2 mV; x = (V1, I1, V2, I2)
  printf('Av = %.6g\n', real(x(3) / x(1)));
  printf('Ai = %.6g\n', real(x(4) / x(2)));
  printf('Zent = %.6g Ω\n', real(x(1) / x(2)));
  printf('Zsal = %.6g kΩ\n', real(zsal(red, 800) / 1e3));
  printf('Vo/Vs = %.6g\n', real(x(3) / 3.2e-3));
  printf('Vo = %.6g mV\n', real(x(3) * 1e3));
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
