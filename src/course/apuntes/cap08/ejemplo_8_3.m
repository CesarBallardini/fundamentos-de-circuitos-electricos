function ejemplo_8_3()
  % Ejemplo 8.3 (Alexander y Sadiku, 3.ª ed., sección 8.3, p. 324): raíces de un RLC serie.
  % R = 40 ohm, L = 4 H, C = 1/4 F: alfa = R/2L, omega0 = 1/sqrt(LC), s = -alfa +- sqrt(alfa^2 - omega0^2).
  % Respuesta del libro: s1 = -0.101 y s2 = -9.899; sobreamortiguado.
  R = 40;  L = 4;  C = 0.25;
  alfa = R / (2 * L);
  omega0 = 1 / sqrt(L * C);
  raiz = sqrt(alfa^2 - omega0^2);
  imprimir({'α [Np/s]', alfa; 'ω0 [rad/s]', omega0; 's1 [1/s]', -alfa + raiz; 's2 [1/s]', -alfa - raiz; ...
            'caso', tipo(alfa, omega0)});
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

function texto = tipo(alfa, omega0)
  % Tipo de amortiguamiento a partir de alfa y omega0.
  if abs(alfa - omega0) <= 1e-9 * max(abs(alfa), abs(omega0))
    texto = 'críticamente amortiguado';
  elseif alfa > omega0
    texto = 'sobreamortiguado';
  else
    texto = 'subamortiguado';
  end
end
