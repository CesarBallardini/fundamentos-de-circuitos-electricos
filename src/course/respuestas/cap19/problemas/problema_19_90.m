function problema_19_90()
  % Problema 19.90 (Alexander y Sadiku, 3.ª ed., sección 19.9): carga, ganancias y tensión de un transistor.
  hie = 2e3; hre = 1e-4; hfe = 120; hoe = 20e-6;
  RL = (hie - 1500) / (hre * hfe - (hie - 1500) * hoe);   % de Zent = 1500 ohm
  red = ecuaciones_h([hie hre; hfe hoe]);
  x = cargada(red, 4e-3, 600, RL);   % x = (V1, I1, V2, I2)
  printf('a) RL = %.6g Ω\n', real(RL));
  printf('b) Av = %.6g\n', real(x(3) / x(1)));
  printf('b) Ai = %.6g\n', real(x(4) / x(2)));
  printf('b) Zsal = %.6g Ω\n', real(zsal(red, 600)));
  printf('c) Vcarga = %.6g V\n', real(x(3)));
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
