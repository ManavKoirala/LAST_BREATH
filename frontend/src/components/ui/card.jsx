import * as React from 'react';
import { cn } from '../../lib/utils.js';
export const Card = React.forwardRef(({ className, ...props }, ref) => <section ref={ref} className={cn('rounded-xl border border-white/10 bg-stone-950/70 text-stone-100 shadow-xl shadow-black/20 backdrop-blur-xl', className)} {...props} />);
Card.displayName = 'Card';
export const CardHeader = ({ className, ...props }) => <header className={cn('flex flex-col gap-1.5 p-5', className)} {...props} />;
export const CardTitle = ({ className, ...props }) => <h2 className={cn('text-lg font-semibold tracking-wide text-amber-100', className)} {...props} />;
export const CardDescription = ({ className, ...props }) => <p className={cn('text-sm text-stone-400', className)} {...props} />;
export const CardContent = ({ className, ...props }) => <div className={cn('p-5 pt-0', className)} {...props} />;
