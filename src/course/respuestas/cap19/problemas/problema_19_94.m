function problema_19_94()
  % Problema 19.94 (Alexander y Sadiku, 3.ª ed., sección 19.9): dos etapas iguales en cascada.
  T = t_de_h([200 0; 100 1e-6]);
  x = cargada(ecuaciones_t(T * T), 1, 0, 4e3);   % las dos etapas en cascada; x = (V1, I1, V2, I2)
  printf('Av = %.6g\n', real(x(3) / x(1)));
  printf('Zent = %.6g Ω\n', real(x(1) / x(2)));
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


function t = t_de_h(h)
  % Matriz de transmisión de una red h (tabla 19.1): [-Dh, -h11; -h22, -1]/h21.
  t = [-det(h) -h(1, 1); -h(2, 2) -1] / h(2, 1);
end

function red = ecuaciones_t(t)
  % Las dos ecuaciones de transmisión, V1 = A V2 - B I2 e I1 = C V2 - D I2, como filas de (V1, I1, V2, I2).
  red = [1 0 -t(1, 1) t(1, 2); 0 1 -t(2, 1) t(2, 2)];
end
