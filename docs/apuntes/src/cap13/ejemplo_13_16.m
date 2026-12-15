function ejemplo_13_16()
  % Ejemplo 13.16 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 594): acoplar un altavoz a un amplificador.
  % n^2 = ZL/ZTh; P = |I|^2 R con VTh = 1 V (eficaz), sin y con el transformador.
  % Respuesta del libro: n = 0.25; 288 µW y 1302 µW por V^2 de VTh.
  ZTh = 192; ZL = 12; VTh = 1;
  n = sqrt(ZL / ZTh);
  printf('n = %.6g\n', n);
  printf('P sin transformador = %.6g µW\n', (VTh / (ZTh + ZL))^2 * ZL * 1e6);
  printf('P con transformador = %.6g µW\n', (VTh / (ZTh + ZL / n^2))^2 * ZL / n^2 * 1e6);
end
