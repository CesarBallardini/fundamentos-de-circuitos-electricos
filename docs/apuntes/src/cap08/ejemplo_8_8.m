function ejemplo_8_8()
  % Ejemplo 8.8 (Alexander y Sadiku, 3.ª ed., sección 8.6, pp. 337–339): respuesta escalón de un RLC paralelo.
  % 4 A en paralelo con 20 H; interruptor; 20 ohm, 8 mF y 20 ohm con 30u(-t) V. RLC paralelo de 10 ohm después.
  % Respuesta del libro: i = 4 + 0.0655(e^(-0.5218t) - e^(-11.978t)) A; iR = 0.785e^(-11.978t) - 0.0342e^(-0.5218t) A.
  i_s = 4;  R20 = 20;  L = 20;  C = 8e-3;
  i0 = i_s;
  v0 = 30 * R20 / (R20 + R20);
  R = R20 * R20 / (R20 + R20);
  alfa = 1 / (2 * R * C);
  omega0 = 1 / sqrt(L * C);
  raiz = sqrt(alfa^2 - omega0^2);
  s1 = -alfa - raiz;  s2 = -alfa + raiz;
  di0 = v0 / L;
  a = di0 / (s2 - s1);
  imprimir({'i(0) [A]', i0; 'v(0) [V]', v0; 'di/dt(0) [A/s]', di0; 'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; ...
            's1 [1/s]', s1; 's2 [1/s]', s2; 'A [A]', a; 'i(∞) [A]', i_s; ...
            'iR, término en s1 [A]', -L * a * s1 / R20; 'iR, término en s2 [A]', L * a * s2 / R20});
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end
