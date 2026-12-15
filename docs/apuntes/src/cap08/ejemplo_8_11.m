function ejemplo_8_11()
  % Ejemplo 8.11 (Alexander y Sadiku, 3.ª ed., sección 8.8, pp. 344–346): filtro activo con un seguidor de tensión.
  % Filtro Sallen-Key: R1 = R2 = 10 kohm, C1 = 20 uF, C2 = 100 uF, vs = 10u(t) mV.
  % Respuesta del libro: vo(t) = 10 - e^(-t)(10 cos 2t + 5 sen 2t) mV.
  R1 = 10e3;  R2 = 10e3;  C1 = 20e-6;  C2 = 100e-6;
  vs = 10;   % mV
  a1 = 1 / (R1 * C2) + 1 / (R2 * C2);
  a0 = 1 / (R1 * R2 * C1 * C2);
  alfa = a1 / 2;  omega0 = sqrt(a0);
  omega_d = sqrt(omega0^2 - alfa^2);
  vo_inf = vs;
  a = 0 - vo_inf;
  b = (0 + alfa * a) / omega_d;
  imprimir({'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 'ωd [rad/s]', omega_d; 'vo(∞) [mV]', vo_inf; ...
            'A [mV]', a; 'B [mV]', b});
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
