import * as ProgressPrimitive from '@radix-ui/react-progress';
import { cn } from '../../lib/utils.js';
export const Progress = ({ className, value = 0, ...props }) => <ProgressPrimitive.Root className={cn('relative h-1.5 w-full overflow-hidden rounded-full bg-white/10', className)} {...props}><ProgressPrimitive.Indicator className="h-full w-full flex-1 bg-amber-300 transition-transform duration-300" style={{ transform: `translateX(-${100 - Math.max(0, Math.min(100, value))}%)` }}/></ProgressPrimitive.Root>;
